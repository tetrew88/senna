"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceExtraDataUpdated
    target = InterfaceTarget()
