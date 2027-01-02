"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceExtraDataUpdated
    target = InterfaceTarget()
