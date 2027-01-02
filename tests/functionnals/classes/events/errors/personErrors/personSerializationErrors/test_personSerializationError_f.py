"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personSerializationErrors.personSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonSerializationError
    target = PersonTarget()
