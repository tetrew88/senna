"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedSerializeSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeSystemComponent
    target = SystemComponentTarget()
