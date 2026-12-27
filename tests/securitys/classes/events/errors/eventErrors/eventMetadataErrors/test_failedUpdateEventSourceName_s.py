"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEventSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEventSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEventSourceName
    target = EventTarget()
