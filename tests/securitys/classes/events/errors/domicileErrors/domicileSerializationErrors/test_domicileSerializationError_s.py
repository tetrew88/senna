"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileSerializationErrors.domicileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileSerializationError
    target = DomicileTarget()