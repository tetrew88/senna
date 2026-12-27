"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentTagsUpdated
    target = SystemComponentTarget()
