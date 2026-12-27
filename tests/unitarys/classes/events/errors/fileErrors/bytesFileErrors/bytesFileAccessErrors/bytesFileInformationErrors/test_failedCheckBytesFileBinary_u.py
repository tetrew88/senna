"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileBinary import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesFileBinary_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileBinary

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesFileBinary
    target = BytesFileTarget()
    mothers = (BytesFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesFileInformationError",
        "event": "failed check bytes file binary",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file binary error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file binary error"
    }
