"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessTagsUpdated
    target = ExternalProcessTarget()
