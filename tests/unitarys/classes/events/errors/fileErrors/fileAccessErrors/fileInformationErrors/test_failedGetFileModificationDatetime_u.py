"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetFileModificationDatetime
    target = FileTarget()
    mothers = (FileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "fileInformationError",
        "event": "failed get file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get file modification datetime error"
    }
