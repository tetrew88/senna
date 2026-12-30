"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileSerializationEvents.domicileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileSerialized
    target = DomicileTarget()