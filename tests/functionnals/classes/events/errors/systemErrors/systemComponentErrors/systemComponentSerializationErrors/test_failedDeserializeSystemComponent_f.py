"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedDeserializeSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeSystemComponent
    target = SystemComponentTarget()
