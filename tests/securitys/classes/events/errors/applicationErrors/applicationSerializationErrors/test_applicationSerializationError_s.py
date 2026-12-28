"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationSerializationErrors.applicationSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationSerializationError
    target = ApplicationTarget()
