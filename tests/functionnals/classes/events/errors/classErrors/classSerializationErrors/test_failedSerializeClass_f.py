"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedSerializeClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeClass
    target = MainClassTarget()
