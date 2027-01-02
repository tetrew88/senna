"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceDescriptionUpdated
    target = InterfaceTarget()
