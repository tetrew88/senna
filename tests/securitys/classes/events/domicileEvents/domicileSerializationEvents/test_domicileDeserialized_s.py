"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileSerializationEvents.domicileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileDeserialized
    target = DomicileTarget()