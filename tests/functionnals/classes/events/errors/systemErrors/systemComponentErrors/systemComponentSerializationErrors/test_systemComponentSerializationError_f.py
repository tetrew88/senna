"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.systemComponentSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentSerializationError
    target = SystemComponentTarget()
