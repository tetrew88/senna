"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processSerializationErrors.processSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessSerializationError
    target = ProcessTarget()
