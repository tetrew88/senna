"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessTagAdded
    target = ExternalProcessTarget()
