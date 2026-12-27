"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventIdentity
    target = EventTarget()
