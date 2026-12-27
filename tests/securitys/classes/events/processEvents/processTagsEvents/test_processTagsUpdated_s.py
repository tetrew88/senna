"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessTagsUpdated
    target = ProcessTarget()
