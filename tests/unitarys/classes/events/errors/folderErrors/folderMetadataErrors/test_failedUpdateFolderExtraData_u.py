"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFolderExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFolderExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFolderExtraData
    target = FolderTarget()
    mothers = (FolderMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "folderMetadataError",
        "event": "failed update folder extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update folder extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update folder extra data error"
    }
