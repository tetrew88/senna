"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEventExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEventExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEventExtraData
    target = EventTarget()
