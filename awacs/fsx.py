# Copyright (c) 2012-2021, Mark Peek <mark@peek.org>
# All rights reserved.
#
# See LICENSE file for full license.

from typing import Optional

from .aws import Action as BaseAction
from .aws import BaseARN

service_name = "Amazon FSx"
prefix = "fsx"


class Action(BaseAction):
    def __init__(self, action: Optional[str] = None) -> None:
        super().__init__(prefix, action)


class ARN(BaseARN):
    def __init__(self, resource: str = "", region: str = "", account: str = "") -> None:
        super().__init__(
            service=prefix, resource=resource, region=region, account=account
        )


AssociateFileGateway = Action("AssociateFileGateway")
AssociateFileSystemAliases = Action("AssociateFileSystemAliases")
BypassSnaplockEnterpriseRetention = Action("BypassSnaplockEnterpriseRetention")
CancelDataRepositoryTask = Action("CancelDataRepositoryTask")
CopyBackup = Action("CopyBackup")
CopySnapshotAndUpdateVolume = Action("CopySnapshotAndUpdateVolume")
CreateAndAttachS3AccessPoint = Action("CreateAndAttachS3AccessPoint")
CreateBackup = Action("CreateBackup")
CreateClusterPeer = Action("CreateClusterPeer")
CreateDataRepositoryAssociation = Action("CreateDataRepositoryAssociation")
CreateDataRepositoryTask = Action("CreateDataRepositoryTask")
CreateFileCache = Action("CreateFileCache")
CreateFileSystem = Action("CreateFileSystem")
CreateFileSystemFromBackup = Action("CreateFileSystemFromBackup")
CreateSnapmirrorPolicy = Action("CreateSnapmirrorPolicy")
CreateSnapmirrorRelationship = Action("CreateSnapmirrorRelationship")
CreateSnapshot = Action("CreateSnapshot")
CreateSnapshotPolicy = Action("CreateSnapshotPolicy")
CreateStorageVirtualMachine = Action("CreateStorageVirtualMachine")
CreateStorageVirtualMachinePeer = Action("CreateStorageVirtualMachinePeer")
CreateVolume = Action("CreateVolume")
CreateVolumeFromBackup = Action("CreateVolumeFromBackup")
DeleteBackup = Action("DeleteBackup")
DeleteClusterPeer = Action("DeleteClusterPeer")
DeleteDataRepositoryAssociation = Action("DeleteDataRepositoryAssociation")
DeleteFileCache = Action("DeleteFileCache")
DeleteFileSystem = Action("DeleteFileSystem")
DeleteResourcePolicy = Action("DeleteResourcePolicy")
DeleteSnapmirrorPolicy = Action("DeleteSnapmirrorPolicy")
DeleteSnapmirrorRelationship = Action("DeleteSnapmirrorRelationship")
DeleteSnapshot = Action("DeleteSnapshot")
DeleteSnapshotPolicy = Action("DeleteSnapshotPolicy")
DeleteStorageVirtualMachine = Action("DeleteStorageVirtualMachine")
DeleteStorageVirtualMachinePeer = Action("DeleteStorageVirtualMachinePeer")
DeleteVolume = Action("DeleteVolume")
DescribeAssociatedFileGateways = Action("DescribeAssociatedFileGateways")
DescribeBackups = Action("DescribeBackups")
DescribeClusterPeers = Action("DescribeClusterPeers")
DescribeDataRepositoryAssociations = Action("DescribeDataRepositoryAssociations")
DescribeDataRepositoryTasks = Action("DescribeDataRepositoryTasks")
DescribeFileCaches = Action("DescribeFileCaches")
DescribeFileSystemAliases = Action("DescribeFileSystemAliases")
DescribeFileSystems = Action("DescribeFileSystems")
DescribeS3AccessPointAttachments = Action("DescribeS3AccessPointAttachments")
DescribeSharedVpcConfiguration = Action("DescribeSharedVpcConfiguration")
DescribeSnapmirrorPolicies = Action("DescribeSnapmirrorPolicies")
DescribeSnapmirrorRelationships = Action("DescribeSnapmirrorRelationships")
DescribeSnapshotPolicies = Action("DescribeSnapshotPolicies")
DescribeSnapshots = Action("DescribeSnapshots")
DescribeStorageVirtualMachinePeers = Action("DescribeStorageVirtualMachinePeers")
DescribeStorageVirtualMachines = Action("DescribeStorageVirtualMachines")
DescribeVolumes = Action("DescribeVolumes")
DetachAndDeleteS3AccessPoint = Action("DetachAndDeleteS3AccessPoint")
DisassociateFileGateway = Action("DisassociateFileGateway")
DisassociateFileSystemAliases = Action("DisassociateFileSystemAliases")
GetResourcePolicy = Action("GetResourcePolicy")
ListTagsForResource = Action("ListTagsForResource")
ManageBackupPrincipalAssociations = Action("ManageBackupPrincipalAssociations")
PutResourcePolicy = Action("PutResourcePolicy")
ReleaseFileSystemNfsV3Locks = Action("ReleaseFileSystemNfsV3Locks")
RestoreVolumeFromSnapshot = Action("RestoreVolumeFromSnapshot")
StartMisconfiguredStateRecovery = Action("StartMisconfiguredStateRecovery")
TagResource = Action("TagResource")
UntagResource = Action("UntagResource")
UpdateClusterPeer = Action("UpdateClusterPeer")
UpdateDataRepositoryAssociation = Action("UpdateDataRepositoryAssociation")
UpdateFileCache = Action("UpdateFileCache")
UpdateFileSystem = Action("UpdateFileSystem")
UpdateSharedVpcConfiguration = Action("UpdateSharedVpcConfiguration")
UpdateSnapmirrorPolicy = Action("UpdateSnapmirrorPolicy")
UpdateSnapmirrorRelationship = Action("UpdateSnapmirrorRelationship")
UpdateSnapshot = Action("UpdateSnapshot")
UpdateSnapshotPolicy = Action("UpdateSnapshotPolicy")
UpdateStorageVirtualMachine = Action("UpdateStorageVirtualMachine")
UpdateStorageVirtualMachinePeer = Action("UpdateStorageVirtualMachinePeer")
UpdateVolume = Action("UpdateVolume")
