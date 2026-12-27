"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFolderIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFolderIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFolderIdentity
    target = FolderTarget()
    mothers = (FolderMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "folderMetadataError",
        "event": "failed update folder identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update folder identity error",
        "classDescription": "class contained all basic information/functinality of a failed update folder identity error"
    }
