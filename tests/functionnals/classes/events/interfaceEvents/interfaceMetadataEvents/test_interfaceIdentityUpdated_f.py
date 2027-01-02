"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceIdentityUpdated
    target = InterfaceTarget()
