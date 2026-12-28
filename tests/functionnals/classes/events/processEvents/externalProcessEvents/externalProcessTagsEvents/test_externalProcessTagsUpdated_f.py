"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessTagsUpdated
    target = ExternalProcessTarget()
