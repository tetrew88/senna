"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventDescription
    target = EventTarget()
