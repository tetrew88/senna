"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceSourceNameUpdated
    target = InterfaceTarget()
