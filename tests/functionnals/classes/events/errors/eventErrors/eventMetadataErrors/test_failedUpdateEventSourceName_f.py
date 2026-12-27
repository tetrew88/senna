"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventSourceName
    target = EventTarget()
