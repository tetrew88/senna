"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEventIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEventIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEventIdentity
    target = EventTarget()
