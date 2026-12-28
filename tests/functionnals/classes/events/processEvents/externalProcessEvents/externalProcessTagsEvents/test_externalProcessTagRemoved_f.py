"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessTagRemoved
    target = ExternalProcessTarget()
