"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorSerializationErrors.exteriorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorSerializationError
    target = ExteriorTarget()