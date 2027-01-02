"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceIdentityUpdated
    target = InterfaceTarget()
