"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessTagAdded
    target = ExternalProcessTarget()
