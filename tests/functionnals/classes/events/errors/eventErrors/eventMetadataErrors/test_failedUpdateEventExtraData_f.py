"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventExtraData
    target = EventTarget()
