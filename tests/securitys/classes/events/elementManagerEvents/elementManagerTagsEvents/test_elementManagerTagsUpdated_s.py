"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerTagsUpdated
    target = ElementManagerTarget()