"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.failedCheckNoteEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNoteEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNoteEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNoteEquality
    target = NoteTarget()
    mothers = (NoteComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "noteComparisonError",
        "event": "failed check note equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check note equality error",
        "classDescription": "class contained all basic information/functinality of a failed check note equality error"
    }
