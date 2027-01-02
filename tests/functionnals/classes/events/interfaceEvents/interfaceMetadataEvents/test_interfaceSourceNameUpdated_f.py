"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceSourceNameUpdated
    target = InterfaceTarget()
