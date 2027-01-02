"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedCheckNoteConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNoteConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNoteConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNoteConformity
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "noteStateError",
        "event": "failed check note conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check note conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check note conformity error"
    }
