"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerIdentityUpdated
    target = ElementManagerTarget()