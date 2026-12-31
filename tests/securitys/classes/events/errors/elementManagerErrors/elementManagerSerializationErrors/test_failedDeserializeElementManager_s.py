"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerSerializationErrors.failedDeserializeElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeElementManager
    target = ElementManagerTarget()