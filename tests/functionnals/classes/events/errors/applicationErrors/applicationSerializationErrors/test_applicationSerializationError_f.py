"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationSerializationErrors.applicationSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationSerializationError
    target = ApplicationTarget()
