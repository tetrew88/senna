"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedSerializeClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeClass
    target = MainClassTarget()
