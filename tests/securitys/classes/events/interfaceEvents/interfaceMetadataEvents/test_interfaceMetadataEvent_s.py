"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceMetadataEvent
    target = InterfaceTarget()
