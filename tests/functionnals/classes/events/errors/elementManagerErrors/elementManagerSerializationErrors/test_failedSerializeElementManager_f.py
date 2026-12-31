"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerSerializationErrors.failedSerializeElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeElementManager
    target = ElementManagerTarget()