"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedSerializeSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeSystemComponent
    target = SystemComponentTarget()
