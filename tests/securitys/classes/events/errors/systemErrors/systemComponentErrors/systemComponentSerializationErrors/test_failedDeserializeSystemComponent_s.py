"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedDeserializeSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeSystemComponent
    target = SystemComponentTarget()
