"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerSourceNameUpdated
    target = ElementManagerTarget()