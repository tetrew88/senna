"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessExtraDataUpdated
    target = ExternalProcessTarget()
