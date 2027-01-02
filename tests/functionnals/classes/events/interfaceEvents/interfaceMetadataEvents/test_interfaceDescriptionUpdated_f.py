"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceDescriptionUpdated
    target = InterfaceTarget()
