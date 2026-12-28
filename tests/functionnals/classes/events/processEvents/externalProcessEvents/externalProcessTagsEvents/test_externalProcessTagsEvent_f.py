"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessTagsEvent
    target = ExternalProcessTarget()
