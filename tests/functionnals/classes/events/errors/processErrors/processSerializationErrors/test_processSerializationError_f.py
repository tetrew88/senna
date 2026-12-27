"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processSerializationErrors.processSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessSerializationError
    target = ProcessTarget()
