"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.noteComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_noteComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the NoteComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = NoteComparisonError
    target = NoteTarget()
    mothers = (ClassComparisonError, NoteError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "noteComparisonError",
        "event": "note comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of note comparison error",
        "classDescription": "class contained all basic information/functinality of all note comparison error of the core"
    }
