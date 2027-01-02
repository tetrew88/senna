"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceTagsEvent
    target = InterfaceTarget()
