"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentTagsUpdated
    target = SystemComponentTarget()
