"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorSerializationErrors.exteriorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorSerializationError
    target = ExteriorTarget()