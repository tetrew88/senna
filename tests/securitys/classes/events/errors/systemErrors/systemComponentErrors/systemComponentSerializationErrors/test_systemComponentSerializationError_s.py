"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.systemComponentSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentSerializationError
    target = SystemComponentTarget()
