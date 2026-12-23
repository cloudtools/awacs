import json
import unittest

import awacs.aws as aws
import awacs.s3 as s3


class TestConditions(unittest.TestCase):
    def test_for_all_values(self):
        c = aws.Condition(
            aws.ForAllValuesStringLike(
                "dynamodb:requestedAttributes", ["PostDateTime", "Message", "Tags"]
            )
        )
        pd = aws.PolicyDocument(
            Statement=[
                aws.Statement(
                    Action=[s3.ListBucket],
                    Effect=aws.Allow,
                    Resource=[s3.ARN("myBucket")],
                    Condition=c,
                )
            ]
        )
        self.assertEqual(
            {
                "Statement": [
                    {
                        "Action": ["s3:ListBucket"],
                        "Condition": {
                            "ForAllValues:StringLike": {
                                "dynamodb:requestedAttributes": [
                                    "PostDateTime",
                                    "Message",
                                    "Tags",
                                ]
                            }
                        },
                        "Effect": "Allow",
                        "Resource": ["arn:aws:s3:::myBucket"],
                    }
                ]
            },
            json.loads(pd.to_json()),
        )

    def test_same_operator_with_different_keys(self):
        c = aws.Condition(
            [
                aws.StringEquals(aws.PrincipalOrgID, "o-example"),
                aws.StringEquals(aws.SourceAccount, "123456789012"),
                aws.Bool(aws.SecureTransport, True),
            ]
        )
        self.assertEqual(
            {
                "StringEquals": {
                    "aws:PrincipalOrgID": "o-example",
                    "aws:SourceAccount": "123456789012",
                },
                "Bool": {"aws:SecureTransport": True},
            },
            json.loads(c.to_json()),
        )

    def test_same_operator_leaves_the_elements_unchanged(self):
        first = {aws.PrincipalOrgID: "o-example"}
        c = aws.Condition(
            [
                aws.StringEquals(first),
                aws.StringEquals(aws.SourceAccount, "123456789012"),
            ]
        )
        c.to_json()
        self.assertEqual({aws.PrincipalOrgID: "o-example"}, first)

    def test_same_operator_and_key_with_different_values(self):
        c = aws.Condition(
            [
                aws.StringNotEquals(aws.SourceAccount, "111111111111"),
                aws.StringNotEquals(aws.SourceAccount, "222222222222"),
            ]
        )
        with self.assertRaisesRegex(ValueError, "aws:SourceAccount"):
            c.to_json()
