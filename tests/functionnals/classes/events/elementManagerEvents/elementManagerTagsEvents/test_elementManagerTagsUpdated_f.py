"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerTagsUpdated
    target = ElementManagerTarget()