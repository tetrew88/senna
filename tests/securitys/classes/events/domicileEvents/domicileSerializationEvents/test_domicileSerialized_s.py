"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileSerializationEvents.domicileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileSerialized
    target = DomicileTarget()