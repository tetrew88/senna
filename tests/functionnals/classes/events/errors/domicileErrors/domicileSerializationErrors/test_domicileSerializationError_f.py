"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileSerializationErrors.domicileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileSerializationError
    target = DomicileTarget()