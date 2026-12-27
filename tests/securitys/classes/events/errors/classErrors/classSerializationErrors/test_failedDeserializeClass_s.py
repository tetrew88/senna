"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedDeserializeClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeClass
    target = MainClassTarget()
