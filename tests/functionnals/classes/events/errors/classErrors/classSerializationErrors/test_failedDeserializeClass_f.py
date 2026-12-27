"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedDeserializeClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeClass
    target = MainClassTarget()
