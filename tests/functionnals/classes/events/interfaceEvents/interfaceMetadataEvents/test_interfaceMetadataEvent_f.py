"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceMetadataEvent
    target = InterfaceTarget()
