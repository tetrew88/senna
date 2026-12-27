"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessTagsUpdated
    target = ProcessTarget()
