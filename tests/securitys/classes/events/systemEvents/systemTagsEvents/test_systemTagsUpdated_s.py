"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemTagsUpdated
    target = SystemTarget()
