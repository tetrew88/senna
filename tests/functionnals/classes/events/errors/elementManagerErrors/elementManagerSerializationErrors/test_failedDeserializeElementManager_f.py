"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerSerializationErrors.failedDeserializeElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeElementManager
    target = ElementManagerTarget()