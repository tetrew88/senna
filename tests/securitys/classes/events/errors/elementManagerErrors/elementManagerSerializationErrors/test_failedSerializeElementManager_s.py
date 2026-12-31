"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerSerializationErrors.failedSerializeElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeElementManager
    target = ElementManagerTarget()