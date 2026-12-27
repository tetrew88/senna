"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemTagsUpdated
    target = SystemTarget()
