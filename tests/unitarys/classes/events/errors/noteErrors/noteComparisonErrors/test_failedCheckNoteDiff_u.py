"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.failedCheckNoteDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNoteDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNoteDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNoteDiff
    target = NoteTarget()
    mothers = (NoteComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "noteComparisonError",
        "event": "failed check note diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check note diff error",
        "classDescription": "class contained all basic information/functinality of a failed check note diff error"
    }
