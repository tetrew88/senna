"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceTagsEvent
    target = InterfaceTarget()
